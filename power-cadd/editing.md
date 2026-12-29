# Selection, editing, transformations and ports

Observed in Professional Power CADD 6.5.0. Screen coordinates refer to the 640 × 480 VGA window. The Operations Manual sections are identified for procedures that were read but not exercised.

## Temporary selections and permanent entities

- **GROUP → SELECT ALL** highlighted the drawing yellow. **DESELECT ALL** made it white and exposed **RESTORE GROUP**. With **SELECT**, two opposite blank corners (40,170) and (480,310) highlighted the enclosed entity. With **DESELECT**, clicking the line removed the entire combined entity, including the off-stroke port. The normal white indicates the highlight is cleared. The manual also describes using individual entities or the same two-corner window with either selection mode. Select all · Deselect all · Window · Deselect an entity
- **COMBINE → ADD TO GROUP** in BFREE let me click the line at (350,204) and the independent port at (219,269). Both disappeared while pending, with **CANCEL** and **RESTORE** shown. Clicking the lower **COMBINE** committed one entity and it appeared yellow. BCOMB reopens with the same strokes and diamonds as BFREE. The native file contains one entity with a line and two ports where the input had two entity records. To split it, pick the combined entity, then click **SEPARATE**. On-screen strokes and diamonds stay in place. BSEP verifies all three elements became independent entities. The manual gives a second COMBINE procedure without first choosing ADD TO GROUP. Pending selections · Committed · Separate · [BSEP reopened](../testdata/bsep-reopened.png)

## Ports

1. Open a line drawing. Go to **PORTS** and click on the line where a connection should go. On GLINEA, clicking (262,236) produced a small diamond on the line, retained after an explicit GET of BPORT. A click away from any element creates a freestanding diamond. The PORTS tool offers a layer selector.
2. In a drawing tool such as **LINE**, check the **PORTS ON** toggle in the lower part of the right column. With it on, I clicked the horizontal line at (350,236), well away from the port, then entered `1x1y` and Enter. The new line began at the stored port. Clicking the toggle to **PORTS OFF** before the same click and endpoint let the line begin where I clicked on the host. The off switch did not erase the diamond. The new lines are independent geometry in each saved file.
3. To attach an off-stroke port, place it in empty space, then combine it with the host using **COMBINE → ADD TO GROUP**. BCOMB verifies the flat group. Section 9.8 says to turn the port facility off when adding multiple ports and says plots omit port diamonds.

Attached · Standalone · Snap on · Snap off · [Format comparison](edit-format.md)

## MOVE

**MOVE → MOVE** selected the horizontal line at (350,204) on BFREE, then placed the drag point at (320,140). With `PORTS ON`, the line's attached port became the drag point, so it moved from near (262,204) to near (320,140). The free port stayed where it was. The menu exposed **BRING OTHERS**, **EXTEND LINES**, **RECONNECT LINES** and **RESTORE**. According to §8.11, BRING OTHERS applies the same displacement, EXTEND LINES lengthens or trims aligned vertical/horizontal connections, and RECONNECT LINES moves the relevant endpoint of a line. Move and post-placement actions

## Copy and transformations

| Command | Verified procedure and result |
| --- | --- |
| **COPY → COPY/MOVE** | Picked the BFREE line at (350,204), then clicked (325,125). The original stayed and the new line retained the attached port, which snapped to the destination. Menu then showed **REPEAT**, **REPEAT COUNT**, **REPEAT DISTANCE**, **COPY OTHER**. Copy/move |
| **COPY → COPY/ROT** | Picked the original line at (350,204), typed `30` and pressed Enter. A copy rotated 30° anticlockwise about the port. **REPEAT ANGLE** replaced **REPEAT DISTANCE**. Copy/rotate |
| **ROTATE → ROTATE** | Picked the line, typed `30`, pressed Enter. The original rotated about the port. The menu showed **BEG.ANG.=0.000** and **RESTORE**. §9.11 describes setting a beginning angle and **NEW CENTER** before giving the rotation angle. Rotate |
| **SCALE** | Pick the entity, enter the old distance then the new one. With `1` and `.5`, the line shrank by half around the attached port. This changes the object's size. §9.2 says **NEW CENTER** replaces the initial pivot. Scale |
| **TRANSLATE** | Click **SCALE=**, enter `1` and `.5`; click **ROTATION=**, enter `30`. Click **DRAG ALL** to change to **DRAG BOX**. Pick the source and click the destination. ProCadd placed a half-size copy rotated 30°, with the attached port at the new point. **NEW CENTER**, **REPEAT** and **BRING OTHERS** appeared. §9.33 describes choosing the reflection axis under **MIRROR=**. Translate |

§8.21–22 describe the repeat actions after a copy. **REPEAT** applies the last displacement or turn again. **REPEAT COUNT** gives a count, **REPEAT DISTANCE** or **REPEAT ANGLE** a limit, and **COPY OTHER** applies the same operation to another picked item. These extensions were visible. Their effects were not separately checked.

## Attributes and delete

**ATTRIBUTES → ENQUIRE**, then the line in BFREE, reported colour 16, structure 1, width 1 and layer 1. **SET ALL** displayed all four settings. Clicking the plus beside LAYER and then the line applied layer 2 and exposed **RESTORE**. Section 9.4 describes the individual **LAYER**, **WIDTH**, **STRUCTURE** and **COLOR** subcommands, with the menu controls setting the desired value before picking geometry. Enquire · Set all

**DELETE** removes the picked entity immediately. Clicking the line in BFREE removed its attached port and left the standalone port. **RESTORE** appears in the right column after the deletion. After delete

**COPY → COPY ARRAY** opened **ROW SPACE 0.000**, **COL SPACE 0.000**, **ROWS 1**, **COLS 1**. Set those to `.7`, `1`, `2`, `2`, respectively, with Enter after each value. Picking the standalone port made a 2 × 2 rectangle of diamonds, with the starting one included. Positive spacings went up and right. Settings · Array

**MOVE → PLUMB** used an arbitrary point (285,170) to define a vertical guide, then a pick on the line. The attached port moved sideways to the guide. **MOVE → LEVEL** used (310,155) for a horizontal guide and a pick on the line. The port moved vertically to the guide. With the facility on, those commands use the port as the object's pick point. Plumb · Level

**DELETE → RESTORE** (at Y86 in the right column) restored the deleted line and its diamond immediately. Restored

The attribute subcommands each showed only their corresponding bar. The width and structure bars advanced to 2, and colour 16 went down to yellow 15. With `PORTS ON`, the line pick selected the port for the attribute operation, so the line remained visually white and solid. In BATTR only the port layer persisted as a difference from BFREE. LAYER · WIDTH · STRUCTURE · COLOR · ENQUIRE on port

In BCOMB, a pick at (170,204) on the stroke with `PORTS ON` still snapped to the on-stroke port, even though the second, off-stroke port was closer to that click in the window. This one input confirms a multiple-port host remains restricted, but does not establish the policy for choosing between arbitrary ports. Two ports and snapped line

To edit the stroke in BFREE, switch **PORTS OFF**, click **SET ALL**, set colour 15, structure 2, width 2 and layer 2 with the `−` and `+` controls, then click the line. It turned yellow and dotted. The saved file changed only the line's four attribute bytes. Changed line · [Reopened](../testdata/blineat-reopened.png)

**ROTATE → MIRROR** worked after setting **MIR.ANG.** to `45` Enter, picking a point on the intended axis (150,300), then clicking the horizontal line (350,204). It became vertical, with its attached port reflected along with it. The free port stayed put. The first attempt at `0` did not visibly transform the line. 45° reflection
