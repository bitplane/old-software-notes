# EasyCAD 4.07 workshop notes

Help → About reported version 4.07 Demo, dated 10 July 1995. The inspected copy was the cover-disc demo staged in the workshop. The program and its samples were copied into a dedicated Wine 11.0 prefix and run from the installed directory. `ECW.EXE` is a 16-bit Windows executable. The launcher kept network sockets and the actual home directory out of the session, removed the `Z:` drive, and used the private X display :730. Wine's 16-bit startup was blocked by the managed shell, so the offline launcher was run with approval outside that shell.

Start with the application directory as the working directory. The packaged samples can retain a clipped name when unpacked by hand. For example, the installed `SAMPLE.ECW` refers to `DEMOTEXT.TXT`. The raw unpacked support file in this copy was named `DEMOTEXT.TX`, and the drawing showed a missing-file label. In the private installation, copying that support file under the expected name and reopening the drawing restored its two lines of text.

The drawing pane uses an up-positive Y axis. Dragging the mouse shows the pointed location as a crosshair while placing a point. Typed positions and the bottom prompt are easier to see in a dense drawing. A command such as `CIRR` can stay active after a placement. Press Esc when the prompt is still asking for another centre.

For `LIST`, the first window chooses the scope, such as **All** or **Each**. The second window has **Do It** and can combine the selection with And, Or or Not. The result is a separate scrollable window. The list showed coordinates for polygons, circles, arcs, ellipses and text, and displayed colour, layer, style and group information. **Specs → Configure XPs** opens the list of installed modules. Install the supplied XP file and click the main dialog's OK button. The settings persisted after restarting.

## File checks

| Input or operation | Result |
| --- | --- |
| Bundled ECW files | All fourteen displayed across two starts, including both 4.07 files. One run closed during a series of consecutive opens. The file being attempted displayed in a fresh run. |
| Native Open | `OPEN` replaces the drawing on the screen. The demo left the previous title in place in the native sample checks. |
| DXF Open before adding the module | A dialog reported that a DXF import module was needed. |
| DXF Open with `DXFIN.XP` | R12 AC1009 and R14 AC1014 workshop DXFs with tables and several 2D entities displayed. The observed R12 and R14 examples had the same visible geometry. A hand-built minimal AC1009 input with no table definitions acquired a drawing title and an empty view. Opening a file is therefore only part of the check. |
| Save and Save As → EasyCAD Drawing | The demo rejected the commands. Save As accepted entry of a filename first. No ECW output appeared. |
| DXF Save and Save As → AutoCAD (DXF) | The demo rejected both routes. No DXF output appeared. |
| Save As → Windows MetaFile | The demo rejected export of an original rectangle. No WMF output appeared. |
| Print | The dialog asked for a printer. This Wine prefix had none installed. |
| NEW | In a session with a sample open, the command stayed at the bottom and the sample remained on screen. Restarting gave a clear drawing. |

The main **Open Drawing** file list also offers **EasyCAD 2.33+ Drawing** (`.FCD`). With no converter loaded, opening the DOS 2.60 sample reported that an update module was needed and the session stopped responding. After installing the supplied `UPDATE.XP`, the first 2.60 attempt closed the application. On a fresh start with the module already configured, the 2.67 sample displayed a dimensioned part and the 2.60 sample displayed two outlines. Each took its own base filename in the title with an `.ECW` suffix. The source files stayed as FCDs and no ECW files were written.

The demo has the full-looking Save As dialog for ECW, WMF and DXF, with a demonstration limit on completion. The retail 4.07 build was unavailable for comparison. No new drawing files were produced. The R12 and R14 test inputs are existing workshop files. The DOS comparisons are private copies of samples from EasyCAD distribution archives. [DOS 2.60 archive](https://discmaster.textfiles.com/browse/7830/DaytimeExpress.cdr/004a/easycadd.zip) · [DOS 2.67 archive](https://discmaster.textfiles.com/browse/8190/Night%20Owl%27s%20Shareware%20-%20PDSI-006-1%20-%20Night%20Owl%20Corp%20%281992%29.iso/021a/easycadd.zip)

## Practice

The [practice list](drawings/list.md) gives the exact inputs. The simple rectangle and an asymmetric guide plate were made from an empty drawing. The second plate pass added red reference marks on a separate layer. The arc and clipped corner make it easy to spot a mirrored view. The [screen checks](pictures/README.md) show the original geometry and one selection report. No timed rehearsal by hand was measured.

## Guide follow-up

The 4.07 executable and its supplied menu and help files were used in the Wine session. WinHelp displayed Contents and command topics. In 4.07 the follow-up exercised rectangular arrays, symbol definition and references, a multipoly with holes, dimension placement, and macro loading and saving. Grouped parts and the additional save and export checks were run in 4.50. The demo refused Write Part and Clipboard Copy with the same demonstration alert as Save. It wrote a macro with Save Macros, which is included with the fixture replays.

The separate `ecad45.zip` package contains EasyCAD 4.50 dated 7 February 1996. Its About dialog credits Michael Riddle, Susan Montooth, and Kenneth J. Hill. In Wine the Save As attempt did not produce a file. In DOSBox-X with Windows 3.1, 4.50 saved drawings and parts, exported DXF and WMF, and printed PostScript with an Apple LaserWriter driver on FILE:. Use the package's own `ECW1.XP`, `DXFIN.XP`, `DXFOUT.XP`, `UPDATE.XP` and `C_UTILS.XP`. The 4.50 Auto Save setup and Style Bitmap Editor both opened. The 4.50 package contains a 4.11 SAMPLE.ECW. Both 4.07 and 4.50 opened that sample. The 4.07 demo also displayed the 4.50 bracket, symbol, and wide-path drawings. The 4.07 Print dialog opened with the LaserWriter driver installed and the demo refused printing after confirmation. The original test files were reopened in EasyCAD or rendered with a matching output reader. [Fixtures and results](drawings/README.md)

For the live Windows setup the six Windows 3.1 disk images' setup files were merged into one mounted directory. Follow the default Windows installer and choose Apple LaserWriter and the FILE: port to reproduce the print test. Run the EasyCAD installer or place the unpacked program files under their installed names from `ECW.INF`. With hand unpacking on Windows 3.1, put `CTL3DV2.DLL` in the Windows SYSTEM directory, as the installer would. Start `WIN ECW.EXE` from the EasyCAD directory. [DOSBox-X Windows 3.1 setup](https://dosbox-x.com/wiki/Guide%3AInstalling-Windows-3.1x) · [Windows 3.1 disks](https://winworldpc.com/download/41574932-18c3-9a11-c3a4-e284a2c3a570)
