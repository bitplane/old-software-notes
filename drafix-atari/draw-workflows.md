# Draw geometry and annotation in Drafix 1.00

These are live Atari ST observations unless labelled as executable text. See [explored.md](explored.md) for per-command status and [the test drawings](../testdata/README.md) for export-confirmed coordinates.

## Pointer and prompts

- In normal menus Atari ST left selects and right cancels. Watch the command-specific left/right legends. Some point operations show a third function in the persistent mouse legend. During tests the two-button Hatari inputs did not consistently select that third action.
- After a click, allow the rubber-band preview to update before committing. In Hatari's 4 MB ST/EmuTOS setup the cursor is hidden while some previews run. `drive.py pos` reads VDI and can report a stale value while a preview is running. In this setup a read of the raw Line-A position using `drive.py --desktop pos` is still live. For example, a raw position of (112, 66) put the note basepoint preview at about screen (280, 165), a 2.5× scale. Normal menu movement behaves differently. For Python automation, `drive.move(work, ':1560', 112, 66, True)` set the raw position.
- Exact-name file lists use the question-mark pointer. Confirm that the filename row is inverted before selecting it. In this setup, setting the raw position to (55, 15) highlighted the first item. Its nominal text baseline is y44 on the screenshot. A click below the single row closes the list without loading.
- During verification and keyboard prompts, give the app about half a second to switch modes before typing. The Save field can carry the previous filename. Clear it with Backspace. In this setup one filename appeared on the host with a control character after the base name. Normalizing the host filename to `BOX.dwg` left the saved content intact and it reopened. Opening an exact filename under EmuTOS also dropped back to GEM once in an active session. After a fresh launch the same file loaded successfully.
- A right mouse press of about 0.3 seconds closed the drawing prompt more reliably in this setup than the shortest host button tap. A second right press can dismiss a repeat prompt. For a displayed `Push any key to continue.` use a keyboard key.

## Circle

1. Choose **Draw > ArcCir > Circle**. The editor asks `Center circle or set radius`. Select a point in the drawing.
2. The preview shows the stored radius. The sidebar shows `Accept`, `Cancel` and `SetRad`. Left-click again to accept. The command returns to the centre prompt so you can draw more circles with the same radius.
3. Right-click to finish. The default radius tested was 0.500 inches. DFXPORT represents this object as a full arc from 0 to 2π radians.

Circle prompt · [Reopened circle](../testdata/CIRCLE.png)

## Rectangular polygon

1. Choose **Draw > Shape > Box**. Pick the `Box startpoint`.
2. Move to the opposite corner and accept `Box endpoint`. The editor asks `Open or Filled?`.
3. Left-click for the unfilled outline. It returns to `Box startpoint`. Right-click to end the command. The outline is one closed four-vertex polygon.

First prompt · [Reopened box](../testdata/BOX.png)

## Note

1. Choose **Draw > Note > Enter**. At `Enter note (empty line to stop).` type a line and press Return. Press Return on an empty line to finish entering the note.
2. Drafix asks `Select note basepoint -`. Pick a position. Left-click again for the `Okay` action once the text appears at that point.
3. Drafix returns to the note-entry prompt. Return on the empty field leaves the command. Default text is 0.125 inch high and very small at the default view. **Draw > Note > Height** controls note height. The submenu also has **Align**, **Angle**, **Just** and **Font**.

Note prompt · Basepoint prompt · [Reopened note](../testdata/TEXT.png)

## First native comparisons

For the big-endian DWGs, the envelope containing `Gdbg` begins at file offset 0x362 in these three default drawings. The first entity type byte is at 0x36a. Compare CIRCLE with START: circle type 0x02 precedes the pen/layer fields and five big-endian 32-bit floats (centre x, centre y, radius, start angle, sweep angle). Native linear values are four times DFXPORT's inch values in these examples. For example, centre x −6.5 native is −1.625 inches and radius 2.0 native is 0.500 inches. Native angular values match radians in the ASCII export. BOX type 0x10 and TEXT type 0x08 are distinct records. Consult the final reader notes for verified layouts.

## Hatch a closed outline

1. Start with an outline like the box above. **Group > Region** asks for two corners. Pick points outside the box on opposite sides so the whole outline is inside.
2. At `All in region or Limit -` left-click for all. Finish the group command without clearing the group. Grouped outlines appear thicker.
3. Choose **Draw > Hatch > Build**. Drafix reports `Building crosshatch...`. Wait for the stripes and the `Accept` / `Reject` mouse legend. Left accepts. On an ungrouped drawing the same command reports `Nothing in group to shade.`.

Region corners · Hatch preview · Accepted hatch

## Horizontal dimension

1. Choose **Draw > Dimen > Horiz**. Pick the bottom of the first and second extension lines.
2. Pick the location of the dimension line. Drafix shows `Dimension: (Enter empty line to stop).` prefilled with the measured distance, `8.000"` for the left and right edges of the test box.
3. Press Return to keep the measured text, then Return on the next empty line. Wait for the complete preview and the **Accept / Reject** legend. Left-click accepts and Drafix asks for another extension line. Right-click finishes the command.
4. Under EmuTOS, the line first appears with a gap for the text before Drafix has finished preparing the preview. Wait for the text and **Accept / Reject** before clicking.

Computed value · Accepted dimension

Comparing the DFXPORT records for **BOX** and **HATCH** shows that hatching adds ordinary lines. Hatch did not export a special hatch object. Comparing **HATCH** and **DIM** shows that the horizontal dimension adds four lines (two extension lines and two broken dimension-line sections), two type-12 markers (arrowheads) and a note. The binary has raw note type 0x08 and line type 0x01. The ASCII exporter can rearrange records, so compare their contents independently of order.
