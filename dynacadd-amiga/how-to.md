# Running DynaCADD 2.04.04

The four locally held disks have Workbench files. The tested installation put the contents of the `DynaCADD` folders on disks 1, 2 and 4 into one writable application directory. Disk 1 provides the 623,324-byte executable and starting configuration, disk 2 adds fonts, drivers and tutorial files, and disk 4 adds the help file and DEF specification. Disk 3 contains an alternate 534,944-byte executable with the same version string. It was identified by inspection. The supplied hard disk installer was not run.

Keep the Amiga application directory together, including the case of its subdirectories. Create writable `Figures` and `Transfer` folders there if absent. Attach the directory as an Amiga volume called `CAD`. Boot a private Workbench 3.1 volume. At the end of its startup sequence, open Workbench first, then use these Shell commands.

```text
Stack 60000
CD CAD:
CAD:DynaCADD
```

The supplied ReadMe calls for a Shell stack of at least 30,000. The test used 60,000. Use a private copy of the system because DynaCADD remembers the last open part and sheet. A1200 with 8 MiB fast RAM reached the settings dialog. The first 3D tutorial attempt on that configuration remained at the busy pointer. It opened and drew four projections on the working configuration below. The working sessions used Kickstart 3.1, FS-UAE 3.2.35, the A1200/1230 preset and `uae_fpu_model=68882`. FS-UAE displayed a warning about a missing Blizzard boot ROM and still ran the guest. The test does not establish the minimum hardware requirement.

[launch.sh](../tools/launch.sh) shows the tested settings. Workbench, the emulator, its data file, the ROM and the application have to be supplied locally. Attach only private guest directories. Keep BSDSocket and clipboard sharing off. The first Xvfb attempt failed in the host's NVIDIA EGL initialization. Using Mesa software rendering resolved that.

The drawing UI was tested on hidden displays :681 through :685. The active emulator was started at nice level 10. Screenshots in this handoff show only the drawings made during this job.

## Picker details

- A fresh start opens the drawing parameters. The part picker initially looks in `CAD:Parts`. Use **Parent** to reach `CAD:` if saved there. After the part is active, the sheet picker looks in the part's directory.
- A lone `.PRT` may have no 2D geometry. For a full native drawing, open the sheet and keep the matching `.DPT` in its folder.
- **AUTO** after restart uses the last actively opened part. **Teil sichern als** writes the new part and folder, while Auto-Start can still point at the old part.
- Right Amiga+S, +X and +Q were checked for Save, Transfer and Exit. Right Amiga+N brought Workbench forward on this setup. Right Amiga+M returned to the CAD screen. Use the title-strip menu for **Setze → Zeichnung**.
- The two tutorial parts and the working drawings were examined locally. No tutorial geometry is included in the handoff.
