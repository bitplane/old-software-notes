# Files, library parts and plotting

The tests used Professional Power Cadd, Inc. ProCadd 6.5.0 (19 October 1992), a 640 × 480 VGA window in DOSBox-X. Screen positions are in the CAD window. See also the supplied Operations Manual §§10–12 and Appendix E. Registry status is unchanged from the save test.

## Drawing sets and working sessions

Open a file browser via **DWG FILES** at (550,311), then choose its operation. In any of the browsers, click a row first and use the operation at the bottom around (320,413). The green row indicates selection. A **… DIRECTORY** operation applies to a directory. A **… FILE** operation applies to a file. Field editing inserts at the cursor. Home and repeated Delete clear a field without keeping a prefix from the previous value. Enter commits the field and advances to the next one. Pause after opening a selector before issuing clicks. **NEXT PAGE** appears at lower right for a full list.

For a new subdirectory use **CREATE DIRECTORY**, type its DOS name in **FILE NAME**, press Enter, then **CREATE DIRECTORY** at the bottom. The test created PLOTTEST below C:\CAD650\DRAWINGS. Click its row to enter it; click **..** to go up. From **SHELL**, typed DOS commands run relative to C:\CAD650. Type **exit** and wait for the graphics mode to settle before using the CAD menus again.

## Symbols

The program keeps a working symbol set independent of the drawing. **NEW DRAWING** clears geometry and the working symbol set stays available. **SYMBOL** (550,415) shows a strip of ten slots. The default first page uses slot centres around x=26, 79, 131, 184, 237 and so on at y=444. **SHOW AS SAVED** uses each stored picture or name, with a toggle to names only. The small minus and plus next to **PAGE** move between sheets.

1. Draw a source entity. **CREATE SYMBOL** selects one reusable entity. Use **COMBINE** first if the source consists of separate entities.
2. To start a fresh set, use **DELETE ALL** in **SYMBOL**. The source line stays on the drawing. **RESTORE** is offered immediately for the removed working set.
3. Choose **CREATE SYMBOL**, then pick the source line. The marker shows its suggested origin. To change it, use **NEW ORIGIN** and give the new attachment point.
4. Click **NAME=**, press Home, type a name and press Enter. For BAR, enabled **PICTURE** at (550,86). The green option and the entered name are displayed before slot selection. Click an empty slot centre in the bottom strip. The white line is the picture for BAR. Flat objects can place a very low thumbnail within a slot, so target the centre of the slot.
5. **SYM FILES** (550,438) → **SAVE SET** (550,53). Type `BAR.SYM` in **FILE NAME** and commit with Enter. Optional **NUMBER**, **REVISION** and **NAME** are separate library-level fields. Click **SAVE SET** at the bottom. The library's drawing number and revision are independent of the symbol name within a slot.
6. Reload using **SYM FILES → GET SET**. Click the library row and then the bottom **GET SET**. To prove the disk read, the test had first cleared the working set using **DELETE ALL**. On a blank drawing, choose **SYMBOL → ENTER SYMBOL**, then click the centre of the occupied slot. Move the cursor in the drawing area to see the dragged line. Click a position to place the line with its saved origin at that position. Escape leaves the placement tool.

The manual describes **SCALE=** as a ratio between two numbers and **ROTATION=** and **MIRROR=** as angles. **DRAG ALL** draws the visible object during placement; **DRAG BOX** shows its box. For cleanup, **DELETE SYMBOL** acts on the picked slot, **DELETE PAGE** offers **DELETE THIS PAGE**, and **DELETE ALL** clears the working set. Disk files are managed with **SYM FILES**. The matching manual headers for file selectors, combining and deletion are §§11.2 and 11.21–26.

Create form · Selected library · [Retrieved and placed BAR](../testdata/bar-reopened.png)

## Standard parts

A standard part is a drawing kept in a separate library. The default directory is C:\CAD650\STDPARTS. **STD PARTS** opens at (550,450). **SAVE PART** opens the file selector. Supply the explicit DOS name including its chosen suffix, and commit at the bottom. BOX.PRT used the rectangle made by **RECTANGLE** with points `-2x-1y` and `2x1y`, with number BOX, revision A and description Four by two. The geometry bytes equal those of the same rectangle saved as an ordinary drawing in CSEC0.DWG. The two headers differ in the identifying text and in the byte at 0x5D.

**GET PART** (550,28) opens the standard part in a temporary enlarged view. **COMBINE PART** (550,37) appears only in that view. Click it to return to the active drawing with the part inserted. The blank drawing test loaded and combined the whole rectangle. The manual also describes clicking entities or boxing a selection in the part preview before **COMBINE PART** to insert a subset.

GET PART selection · [Temporary preview](../testdata/box-reopened.png) · Inserted into the drawing

## Disk plotting

**PLOT/PRINT** opens **PLOT**. Device name is at (455,325) and **START PLOT** at (320,444). Click the device value, press Home and Delete enough times to clear the previous device, type the new two-character name and press Enter. Without clearing the field, entry inserts text in the existing value. Check the full label before starting. The output test used 1:1, landscape paper and the default pen mapping to pen 1.

- **HP-GL.** Select **PR** and **START PLOT**. The bundled PR driver is a disk-output profile. It writes **C:\PRINT_HP.PLT**. The rectangle tests used 1016 units per inch and the 4×2-inch shape is 4064×2032 plot units. The negative coordinates reflect the plot origin. CADD returns to its drawing menu when done.
- **DMPL.** Device **HI** uses the supplied Houston Instruments driver, at 1000 steps per inch and DOS COM2. To capture in DOSBox-X, use **SHELL** and type `config -set "serial serial2=file file:/path/to/capture.plt"`, substituting a real writable host path in the emulator workspace. The DOS shell prints the selected COM2 target. Type `exit`, return to the main menu, then select **PLOT/PRINT → DEVICE HI → START PLOT**. The tested closed rectangle is 4000×2000 units. Its absolute plot points started at (1299,500) and the stream ends with a pen-up return to (0,0) and an `@` mark.

The resulting plot files are device command streams. The accompanying pictures reconstruct the actual output coordinates. Plot settings in the Operations Manual cover pen assignment, seven line structures, eight widths, paper size/orientation, drawing and output scales, output width/height, device and margins. Plot width and height are the scaled drawing bounds. Per the manual, only enabled layers are sent and an active temporary group limits the plot.

PR setup · HI setup · [HP-GL fixture](../testdata/BOXHP.PLT) · [DMPL fixture](../testdata/BOXDM.PLT)

## Additional file and output checks

**NEW DRAWING → RESTORE** brought back the just-cleared line and its port. **U.S. UNITS / METRIC UNITS** in **NEW DRAWING** specifies the saved file units. The same numerical entry still drew one 4×2-inch rectangle in the running application. Its metric disk coordinates were 2.54 times the US file coordinates, in centimetres. Immediately after the metric save and reopen, a filtered selector showed the metric file and hid the other two drawings from the same folder. **NO FILTER** exposed all three. **COMBINE DRAWING** selected the straight line file and added it across the middle of the current rectangle. The incoming line was initially highlighted yellow. **SAVE DRAWING** on an existing filename displayed `File already exists, Press SAVE again to overwrite`. A second click wrote the replacement and kept the old copy as METBOX.BAK.

The first part of **SORT BY NAME ASC** toggles **NO SORT**. The manual describes clicking the NAME/DATE and ASC/DESC parts to change sort keys and direction. The selected path, directory contents and options can carry between visits.

Directory created · RESTORE · Metric toggle · Combined drawing · Overwrite prompt · NO FILTER

Plotting the same horizontal line with and without its port produced identical 46-byte HP-GL. The port is a snap marker in the editor and contributes no plotted path in that check. Plain line · Ported line · [Byte comparisons](library-format.md)

**DELETE FILE** removed a disposable backup in the scratch drawing directory. Choose the exact file row and click **DELETE FILE** at the bottom. **DELETE DIRECTORY** removed an empty scratch directory via the same selection and commit pattern. Both operations returned to the DWG FILES menu. Test destructive selectors on throwaway copies.

In SYMBOL, entering scale values `2` then `1` displayed `SCALE=0.500`. Entering `90` displayed `ROTATION=90.000`. The tested horizontal BAR inserted at the original settings. The transformed-placement attempt produced no visible stroke and remains unverified. **COMBINE SET** with BAR selected over its active copy completed and preserved the visible library thumbnail. The collision behavior with distinct occupied slots remains open.

**HELP** opens PHDR. Tab followed by Enter opened Position Facilities. **Previous** and **Index** returned to the help index. **eXit** returned to CAD. After the DOS or PHDR window switches back to graphics, inspect the main menu before using a long batch of clicks. The visible keyboard assignments in PHDR provide a useful cross-check against the supplied printed function-key table. Manual §4.34 describes Ctrl+F3 PLAY as a sample of configured system prompts.

An experimental local DMPL disk profile, copied from PR with `format=1` and another file path, opened PHDR on START PLOT and produced no file in that trial. The stock HI profile with DOSBox-X COM2 file capture produced the verified DMPL fixture.
