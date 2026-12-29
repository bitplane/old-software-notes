# Files and utilities in Drafix 1.00 for Atari ST

These observations come from running the preserved Atari build with the workshop Hatari and EmuTOS launcher. See the per-command status in [explored.md](explored.md).

## Drawings and file selection

**File > Drawing > Save** asks for verification. Press the left mouse button, enter a base name, and press Return. Drafix adds `.DWG`. **File > Drawing > Load** asks for verification if a drawing is already active. At the filename prompt, Return lists the default wildcard or you can clear the field and give an exact name including its extension. Select the resulting row with the mouse. The drawing-file selector hotspot lies below the top-left of the question-mark cursor. For the first row in the tested 640×400 layout, the driver's raw Line-A point (55, 15) highlights its text. The keyboard input accepts backslash as a directory separator.

## Save and view a slide

Choose **File > Slide > Save**. At `** VERIFY save slide`, click left (**SAVE**). Enter a base name at `Slide file name -`. The program redraws the sheet in full-screen mode, writes a `.PIC` file, then restores the editor. **File > Slide > View** opens a selector initially ending in `*.pic`. Press Return for the list or type an exact name, then click the slide. Use a mouse button to leave the full-screen slide and allow the editor to repaint. The reopened [LINES.PIC](../testdata/LINES.PIC) shows the two START lines, origin, sheet border and grid dots. It contains the screen image, with drawing editing still done from the original DWG. Save prompt · View prompt · [Reopened slide](../testdata/LINES.png)

## Disk symbols

1. Use **Group > Item** or **Group > Region** to pick an original set of entities. For Region, pick opposite enclosing corners and choose all with the left button at `All in region or Limit -`. Close the picking mode while keeping the group.
2. Choose **Group > Save > Ondisk**. At `Select desired basepoint for new symbol`, click the point in the group that will attach to the insertion point. Enter a short base name at `Enter symbol filename -`. Drafix adds `.SYM`. This saved the two START lines with basepoint at (0, 0).
3. **Draw > Symbol > Select** chooses a symbol source. Use **Draw > Symbol > Enter** to choose an insertion point, wait for the preview and press left (**Accept**) or right (**Reject**). Right-click at the repeat prompt to finish. It remembers the last selected or saved symbol while the session remains active.

The equivalent **File > Symbol > Save** and **Draw > Symbol > Save** routes begin with `Select items to be used` and `Use Group`. Group save menu · Basepoint · Name · Insertion preview

## Libraries are directories

**File > Library > Create** opens a drive list. On a hard disk select C. At `Enter library name -`, enter a rooted Atari directory name followed by a backslash, for example `\CADLIB\`. With this spelling Drafix said `making directory C:\CADLIB` and made a regular directory. `CADLIB` and `\CADLIB` both returned `Improper library name`.

**File > Library > Open** asks for a library type, then a drive, then a directory. Select **Drawing library**, select C and append `CADLIB\` to the default `C:\` field. This makes `C:\CADLIB\` the drawing library. The File **SelLib** entries choose the working directory for their respective commands. A library holds files in their normal formats. Library creation · Library types · Path prompt

## DFXPORT 1.00c

Run `DFXPORT.TOS` from GEM or use the [launcher](how-to.md). At the `(I/E)?` prompt press **E** or **I** alone. Return submits the filename at each of the later prompts. The program processes one conversion and then exits to GEM.

- **E** requests the input DWG, then the output ASCII filename. Include extensions, for example `START.DWG` and `START.ASC`.
- **I** requests an optional blank template DWG, then the ASCII input and a new output DWG. Press Return at the template prompt for the defaults. The conversion of `START.ASC` was opened in the editor. Importing `DIM.ASC` created a 3,101-byte DWG containing the polygon, 95 lines, two markers and the note. DFXPORT can reorder records.

Export prompts · Import prompts

## DFXSETUP 1.00

Start `DFXSETUP.TOS`. The first menu asks for **1 Hard disk system**, **2 Dual floppy system** or **3 Single floppy system**. For the mounted C drive use **1**. The device configuration menu identifies Foresight Resources Corp. and version 1.00. Menu choices take a single letter. Use Return at `Press <Enter> to continue`. Some screens take a moment to finish printing.

| Key | What opens |
| --- | --- |
| A | Show current configuration. This copy reported Atari ST Monochrome, 640×400, 2-level monochrome, Mouse Systems PC Mouse on COM 1, HP 7475A on COM 2 and IBM / Epson MX-FX-LX. |
| B | Configure video display. Keep option A, Atari ST, on this machine. The list also shows PC graphics cards. |
| C | Configure pointer. The menu includes serial mice and digitizer tablets. X returns. |
| D | Configure plotter. The utility asks whether a second serial port is fitted before listing None, HP, Roland and Houston Instrument models. |
| E | Configure printer. The list includes None, IBM / Epson MX-FX-LX, other dot-matrix models, HP ThinkJet and LaserJet. |
| F | Configure drive list. A answers about individual drives, B attempts hardware detection, X returns. The source configuration lists A through E. |
| G | Save configuration and exit. This rewrote the scratch 1,878-byte `DFX.CNF` and returned to GEM. Re-selecting the existing display and printer left the file bytes the same. |
| X | Exit without saving. The X choice also returns from the device submenus. |

Main menu · Current configuration · Display devices · Pointers · Plotters · Printers · Drives
