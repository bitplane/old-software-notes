# BeckerCAD ST files, plot and printer tests

US-1.29 and 1.2 were tested in Hatari 2.6.1, EmuTOS 1.4 and ST High. The private copies had the system, library and auxiliary files combined in a Hatari GEMDOS C: directory. B: was a private writable 720 KB floppy. See [how-to.md](how-to.md) for the launcher. The file below was drawn in the editor as a single solid 0.35 mm line on layer 1. The [fixture directory](../testdata/outputs/README.md) has the saved bytes and previews.

## File menu and Item Selector

| Command | Observed behavior | Capture |
| --- | --- | --- |
| New drawing (Ctrl+N) | “New drawing? The old drawing will be deleted!” defaults to No. Click Yes to clear and return to NEW.CAD. | [Prompt](screens/output/new-dialog.png) |
| Open (Ctrl+;) | At startup it opens the selector. On a nonempty page it asks for confirmation before discarding the current drawing. US-1.29 `OUTLINE.CAD` opened in 1.2 from B: with the same diagonal. Version 1.2 `LINE12.CAD` also opened in US-1.29 with the same horizontal line. | [1.2 cross-open](../testdata/outputs/OUTLINE-CAD.png), [US-1.29 cross-open](screens/output/cross-12-into-129.png), [confirmation](screens/output/open-from-loaded.png) |
| Save (Ctrl+S) | In NEW.CAD it asks whether to save as NEW.CAD. No opens the naming selector. Saved as B:\OUTBOX.CAD. For a named file Ctrl+S writes it in place, renames the earlier bytes to `.BAK`, and returns after the disk write. | [Initial prompt](screens/output/save-first.png), [backup listing](screens/output/rename-picker.png) |
| Save as… | Select a writable drive, enter a filename with the extension in Selection and press Return. US-1.29 native saves go to B: in this setup. C: can open drawings but native saving there raised the error recorded in the start stage. | [Selector](screens/save-selector-129.png) |
| Save picture | Select two corners of a portion of the page, then use the `*.PIC` selector and save to B:. It temporarily shows the scaled picture full-screen, then returns to the drawing. | [Selector](screens/output/picture-selector.png), [full-screen write](screens/output/picture-done.png) |
| Rename file | Item Selector used `*.*`. Selected the disposable B:\OUTBOX.CAD and clicked OK. “New filename?” accepted SCRATCH.CAD with the extension. | [Name prompt](screens/output/rename-dialog.png) |
| Delete file | Selected disposable B:\SCRATCH.CAD using the `*.*` selector and pressed Return. The selector closed immediately. The FAT directory after emulator exit confirmed deletion. There was no second confirmation in US-1.29. | [Selector before deletion](screens/output/delete-picker.png) |
| Quit | “End program? Attention: The drawing doesn't automatically save!” No is the default. Yes returns to the GEM desktop. | [Prompt](screens/output/quit.png), [desktop](screens/output/desktop.png) |

The selector's drive buttons replace the active drive, with a delay while the file list fills. Open defaults to `*.CAD`, Save picture to `*.PIC`, Load driver to `*.PLT`, and Delete file and Rename file to `*.*`. Directory and Selection are separate editable fields. Clicking Directory, pressing Escape, typing `\PLOTTER\*.PLT` on C: and pressing Return refreshed the directory list while leaving the selector open. Clicking a filename then pressing Return loads it. To give an output name, focus Selection, press Escape to clear the field and type the full name. An absent drive can leave the list unpopulated briefly. Cancel returned to the drawing. [Driver list](screens/output/driverdir.png).

The Atari desk menu's **BECKERcad Info...** opens **Program info**. The tested editor identifies itself as US-1.29, author Jürgen Meyer, Data Becker & Abacus, 1989. [Identification](screens/output/desk-info.png).

In Hatari's RGB mode, ST Low shows “BECKERcad doesn't work in low resolution!” and a Cancel button. With RGB and `--tos-res med`, US-1.29 opens the editor with a blue surround and red selected tool. **File → Open** loaded and displayed the 1.2 line fixture in ST Medium. ST High was used for drawing, saving and export tests. [ST Low](screens/output/stlow.png), [ST Medium](screens/output/stmedium-opened.png).

## Save picture

The tested source line's page coordinates were (40.033, 26.689) to (148.896, 103.946) mm. The selected screen corners were about (140, 54) and (360, 220) in the 640 × 400 view, which zoomed the line for the bitmap. The manual, printed page 4-56, describes the result in terms of PaintPro and DEGAS. The tested US-1.29 file is exactly 32,000 bytes. It has no header and decodes as 400 rows of 80 bytes, most significant bit leftmost and set pixels black. Prepending the two PBM header lines `P4` and `640 400`, each with a newline, reopened the fixture at full size. [Reopened picture](../testdata/outputs/OUTLINE-PIC.png).

## Plot directly from BeckerCAD

In **File → Plot**, **Load driver** opens the file selector. Select a file from `PLOTTER`. The live panel has **Interface** buttons Parallel, Serial and File, and **Plot mode** buttons Reduced, Trimmed and Divided. In 1.2, using **File**, **Trimmed** and **Plot** generated the `.PLF` automatically next to the current drawing. Name the drawing first and put it on a writable drive. The data encoding depends on the selected driver. The two disk sets bundle byte-identical `HPGL.PLT`, `EPSON.PLT` and `PS.PLT`. They each showed 0 mm X- and Y-size and 0 pens in the checked dialogs.

| Driver | Version 1.2, writer result | US-1.29, writer result |
| --- | --- | --- |
| HPGL.PLT | 67 bytes, ASCII CRLF. `DF`, `SP1`, `LT`, `PU`, `PA`, `PD`, `SP 0`. XY numbers are 40 coordinate units/mm, with negative file Y for downwards page positions. [Live panel](screens/output/plot12-result.png), [fixture](../testdata/outputs/HPGL.PLF). | “Plotting error!” in File/Reduced. [Alert](screens/output/hpsave.png). |
| EPSON.PLT | 68 bytes, ASCII CRLF. `DF`, `SP1`, `LT`, `LP`, `MA` for move and `DA` for draw, followed by `CH`. XY numbers are 10 coordinate units/mm, with negative file Y for downwards page positions. This is the plotter stream. [Live panel](screens/output/12-plot-epson.png), [fixture](../testdata/outputs/EPSON.PLF). | “Plotting error!” in File/Divided. [Alert](screens/output/epson-attempt.png). |
| PS.PLT | “Plotting error!” in File/Trimmed, followed in one run by `Fehler # 000`, `PC>$000000` and **Abbruch** to the desktop. No PostScript bytes were recoverable. [Alert](screens/output/12-plot-ps.png), [fault](screens/output/12-change-cad.png). | “Plotting error!” in File/Trimmed. [Alert](screens/output/ps-attempt.png). |

US-1.29 left an empty `OUTLINE.PLF` on B: after the direct plot attempts. The test-data package holds the two complete 1.2 plotter streams. HPGL was reopened with hp2xx. The Epson plot preview reads the `MA` and `DA` coordinates with the same direction as the page. The printed manual lists six differently named drivers at pp. 5-22–5-23. The observed tests use the three files present on the disk sets.

## GDOS printer program

`BC_OUT.PRG` identifies itself as BeckerCAD ST Printer Program V 1.4, author Jürgen Meyer. [Information](screens/output/bc-out-about.png). It will launch only after GDOS is resident. Both auxiliary images bundle `AUTO/GDOS1_1.PRG`, `ASSIGN.SYS` (device 21 `PRINTER.SYS`, device 31 `META.SYS`), `BC_OUT.PRG`, `PRINTER.SYS` and `META.SYS`. Their supplied `PRINTER.SYS` files differ. The US-1.29 one matches `PRINTER/FX80.SYS` by size and was used in the floppy test.

Working setup for the printer stream in Hatari:

1. On a blank writable 720 KB Atari ST disk put the six files above while preserving the AUTO directory, and copy in the auxiliary `B_OUTPUT.PAR` and `CADFONTS` folder as well as the original drawing.
2. Boot in ST High from the disk as A:. With Hatari's `--auto 'A:\BC_OUT.PRG'` it loads GDOS from AUTO and then the printer program. To capture parallel printing pass `--printer /path/to/FX-PRINT.PRN`.
3. Choose **File → Open** and open the drawing from A:. The scaled paper view shows the diagonal. Open **Print** and choose the mode. A single-drive installation asks for the driver disk and then a formatted A: disk. In the test the private writable auxiliary was left mounted for both prompts and the print completed. [Driver prompt](screens/output/aux-divided.png), [writable disk prompt](screens/output/aux-quit.png), [printing progress](screens/output/aux-print-next.png).
4. The emulator received 23,423 printer bytes, terminating with a form feed. `ESC L` records hold double-density 8-dot raster columns. `ESC 3` sets the feed step used by LF, CR resets the horizontal position and `ESC 2` restores default line spacing. [Spool](../testdata/outputs/FX-PRINT.PRN) and [preview reopened from its raster commands](../testdata/outputs/FX-PRINT.png).

Other controls observed in the printer program:

- **File** has Open and Exit. **Print** has Reduced, Trimmed, Divided and Metafile. [Print menu](screens/output/bc-out-print.png).
- **Layers → Overview** shows current visible layers as white numbers on black. Clicking layer 1 removed the diagonal from the display. In the GEMDOS C: boot a subsequent action showed “Error occured !” and the program did not resume normally. The separate floppy boot successfully reopened the drawing and printed it. [Overview](screens/output/bc-out-overview.png).
- **Parameters → Form length** asks “Enter length in Inches! (Current value: 11)”. Entered 10 in the floppy session, which rewrote `B_OUTPUT.PAR` as the ASCII value `10` followed by CRLF, four bytes total. After a cold launch the same dialog displayed 10. [Initial prompt](screens/output/aux-form.png), [saved and reopened setting](../testdata/outputs/B_OUTPUT.png).
- The printed manual, pp. 5-25–5-27, describes Reduced as fitting the whole drawing, Trimmed as taking only one full-scale printable region, and Divided as printing the full drawing across multiple sequential sheets. Its specified form-length range is 2 through 12 inches.

### GEM metafile export

The auxiliary `README2.DOC` documents **Print → Metafile** creating `GEMFILE.GEM`. On unmodified disks the Hatari GEMDOS trace reported the literal `GEMFILE.GEM/0` and logged clipping its extension. No output appeared. Both sets ship identical copies of `META.SYS`. On the test work copy of the driver, the 14-byte sequence from offset `0x14be` is `47 45 4d 46 49 4c 45 2e 47 45 4d 2f 30 00`. Replacing the two bytes `2f 30` at offset `0x14c9` with `00 00` stops the filename after `.GEM`, with the driver otherwise byte-identical. An A:-only floppy test with the adjusted driver still yielded no file.

The working setup used a writable mapped C: guest drive, both on EmuTOS 1.4 US (`etos512us.img`) and on EmuTOS 1.3 (`etos1024k.img`). Use a private directory containing the supplied `ASSIGN.SYS`, `B_OUTPUT.PAR`, `BC_OUT.PRG`, `PRINTER.SYS` and `CADFONTS`, the adjusted `META.SYS` and `AUTO/GDOS1_1.PRG`. The assignment line for device 31 reads `31 META.SYS`. Start in ST High with C: mapped and `--auto 'C:\BC_OUT.PRG'`. In BC_OUT open the drawing from the root of C:. Choose [**Print → Metafile**](screens/output/meta-choice.png) and watch for the brief progress box. Hatari's GEMDOS trace shows the device 31 driver opening `GEMFILE.GEM` for creation, writing, and closing it. The 322 bytes from the two ROMs matched exactly. This recipe was tested with the 1.29 auxiliary files and both EmuTOS versions. A supplied 1.2 disk also contains a ready-made `GEMFILE.GEM`, which served only as reference.

The original output has a 24-word little-endian header, version word 100, coordinate mode 2 and page size 210 × 148 mm. VDI opcode 6 at byte `0x120` describes the one line from (283, 188) to (1052, 734). Numerous setup and reset records surround it before the `ffff` end marker. The [saved file](../testdata/outputs/GEMFILE.GEM) was [reopened through the workshop GEM parser](../testdata/outputs/GEMFILE.png).
