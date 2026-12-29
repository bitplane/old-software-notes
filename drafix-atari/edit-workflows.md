# Edit and inspect a drawing in Drafix 1.00

These are live observations on the Atari ST build in Hatari. See [explored.md](explored.md) for individual controls and open branches.

## Select existing objects

**Group > Item** asks `Select items to add or remove`. Point near a drawn line and click left (**Add**). The selected line is drawn thick. Right (**Cancel**) returns to menus and the group remains selected. The third legend is **Remove**. **Group > Clear** clears the working group. **Group > Region** picks two corners, then asks `All in region or Limit -`; left chooses all. The Draw group used it to select a box for hatching.

**Modify > Layer** opens a list of sixteen ranges, 0–15 through 240–255. Left-click a range, then left-click the individual layer in the next list. A strip then offers **All**, **Group**, **Region** and **Item**. Choose **Item**, pick the object and right-click to finish. Inspect using **Check > Item**. The item is highlighted, with type, pen, layer and geometry in the bottom bar. Allow time for both text lines to draw. Right-click to stop inspecting.

## Metadata comparison

[START.DWG](../testdata/START.DWG) to [LAYER2.DWG](../testdata/LAYER2.DWG) holds geometry fixed while moving just the segment (0, 0)–(−4.750, 1.750) inches from layer 0 to layer 2. The first segment of the connected drawing is stored last in START and comes first after this save. Compare entity geometry before comparing attributes, since record order can change on a save.

For a line record at its type byte, the tested first five bytes are `01 00 01 00 06` for type 1 / layer 0 / pen 1, and `01 02 01 00 06` after changing only its layer to 2. This isolates the layer byte at offset +1. The third byte holds 1, agreeing with the item inspector's pen 1. The three numbers in the DFXPORT ASCII line record begin with layer, pen, linetype. The default fixture settings are therefore layer 0 and pen 1. Native line lengths and angles were unchanged by layer assignment.

## Copy a group by a displacement

1. Select the segment with **Group > Item** and right-click to keep the group and exit.
2. Choose **Copy > Move**. Pick `Start basepoint -`, then `End basepoint`. These can be arbitrary grid points. The difference determines the displacement.
3. Pick **Group** in the third strip. At `Copy or move group items -` the mouse legend shows **Copy**, **Exit**, **Move**. Left-click **Copy**. Right-click exits. The test used (0, 0) and (3.875, 0) inches and copied only the selected line.

## Settings prompts

**Params > Project** presents six text fields in sequence. Return accepts each current value. The defaults are title `Drafix 1`, project `Micro CAD`, company `Foresight Resources`, draftsman `lgp`, blank drawing number and revision `1.00`. DFXPORT writes the fields in title, project, company, drawing number, revision and draftsman order. Project fields

**Params > Scale** shows `Scale [Drawing : Actual] - 1.000000 : 1.000000` and gives mouse actions **Set** and **Okay**. **Sheet > Margins** likewise uses **Set** or **Okay**, separately for each margin. The left margin in the starting drawing is 0.750 inches; the top margin is 0.500 inches. **Sheet > Origin** offers **Lower left**, **Center**, **Select**. **Sheet > Size** offers letter sizes A to E, metric A4 to A0 and **Special size**. Initial size is B, 11 × 17 inches.

The **Units** menu offers angular units Degrees, Deg Min Sec and Radians. Linear options include inches, feet, feet–inches, meters, centimeters, millimeters and fractional variants. Precision defaults to 0.001 and offers powers of 10 from 1 to 0.0000001. The initial decimal point is **Period**, the leading zero is **Yes** and the dial is **Absolute x,y**. The other dial choices are relative x,y, absolute polar, relative polar and off.

The **Grids** menu controls visibility separately from snapping. Initial aspect y:x is 1, lock spacing 0.125 inches, hilite spacing 1.000 inch and dot spacing 0.125 inches. **Curlock** offers **Free cursor** and **Lock cursor**, with **Lock cursor** selected initially. **Origin** asks for a grid coordinate.

## Emulator pointer notes

For this 640×400 launch, raw Line-A pointer coordinates (using `drive.py --desktop`) are useful when the visual coordinate stalls. In ordinary Drafix strips, setting raw coordinates to about screen position divided by 2, plus one in each axis, found the labels. In point selection and popup lists the corresponding scale was closer to 2.5. Verify with the menu highlight or the dial. In the `Modify > Layer` list the 0–15 range is near screen (120,44) and layer 2 is near (120,61). Left-click after moving to each row.

## Inspect distances and angles

Select the point mode and the measurement method in the sidebar before opening **Check**. For a grid distance choose **Gridpt** and **Dist > 2pt**, then **Check > Dist**. Pick two grid points. The trial from (0, 0) to (3, 0) returned `Distance = 3.000"`. Choosing **OnItem** instead gives `Select point on line or arc`. For the three-point angle choose **Angle > 3pt**, then **Check > Angle**. The trial at (3, 0), (0, 0), (0, 3) inches in that order reported 315°, so point order matters. **Check > Coord** gave `Coord x 0.000" y 0.000"` at the origin.

## Temporarily hide or erase objects

A line selected with **Group > Item** remained in the drawing after **Mask > Group** hid it. **Mask > Clear** restored its display. **Erase > Item** deleted the line chosen with a left click and stayed active for more picks. Right-click ended the pick mode. Immediately using **Erase > Restore** restored the line.

## Pan and recall a view

Choose **Display > Pan**, then pick a reference point and its new screen position. **Display > Save** opens eight view slots, #0 through #7. Save to a slot, change the view, and choose **Display > Recall** with the same slot. This restored the panned view after **Reset** returned the drawing to the sheet position. **Extent** fitted the loaded geometry to the view and **Last** returned to the previous view. Hiding grids under **Params > Grids > On/off** sped up redraws while checking these commands in the emulator.

On a drawing with an active group, an **Erase > Region** selection covering both lines erased the ungrouped line and left the grouped line visible. **Erase > All** likewise left a grouped line visible in the first trial. **Group > Clear** before confirming **Erase > All** cleared the drawing visibly. **Erase > Group** with left **Yes** explicitly removed the group.
