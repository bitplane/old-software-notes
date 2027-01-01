# Tested setup

Both 880 KiB floppy images are needed. The first boots and auto-runs the program. The startup script expects the second in `DF2:` and assigns its sample and library directories. The executable is 173,128 bytes. The actual screen title reads Rev 2.10.

The working configuration used FS-UAE 3.2.35, an A1200, Kickstart 3.1, 8 MiB fast RAM, and three enabled floppy drives. Insert copies of the program disk in DF0 and the sample disk in DF2. Keep DF1 populated, for example with a writable data floppy. Two copies of the sample disk in DF1 and DF2 also worked. An empty DF1 triggered a disk-wait message during file work. The first disk contains the startup environment, default settings and pattern file.

A directory-backed hard drive labeled `Drawings` worked for native saves. Use a dedicated directory. The one-drawing folder caused software failure #80000005 on both a directory-backed volume and an Amiga floppy. Testing continued with copies of the original samples in the private writing volume, leaving them out of these results. The clean test files can be inspected on the host without exporting them to a remote system. FS-UAE can keep floppy writes in a separate overlay, so use the directory-backed drive if host extraction is needed.

The tests used nested Xvfb displays in the assigned range, software Mesa rendering, no networking for the emulator, and a separate emulator home. FS-UAE warp mode made boot and file operations faster. Wait for the gray title bar and for the busy pointer to clear before selecting a menu. The Amiga menu uses a press-drag-release gesture with the right mouse button. **File > Quit** is the program exit command. FS-UAE's F12+Q ended the emulator during testing.

## Local replay tools

`tools/run_hidden.sh WORK_DIRECTORY DISPLAY_NUMBER` starts the tested FS-UAE layout. In the work directory, put FS-UAE, its `fs-uae.dat`, and a copy of the workshop's `hidden-display.sh` in `bin`. Put the ROM and the three disk copies in `media` as `kick31.rom`, `disk1.adf`, `drive1.adf`, and `disk2.adf`. The launcher only exposes the `out` directory as an Amiga host drive, labeled `Drawings`. Landlock and libseccomp restrict FS-UAE's host access.

`tools/input.py :NUMBER menu:file,2` opens **File > In** in the tested 1024 × 768 Xvfb view. Use `point:X,Y` and `click` for a screenshot location, or `key:x,e,l` for a key sequence. Set `DYNAMICCAD_XTE` to the local `xte` executable if it is outside the command path. These coordinates apply only to the supplied emulator window size.

## Scripted drawing in the workshop box (2027, used for `testdata/fine`)

`tools/fine/` holds the scripts. Work folder `~/work/dynamiccad/` with `amiga/` (the `start.sh`, `stop.sh`, `drive.py`, `amiga.fs-uae` of `programs/pagerender-3d/new/try/`, plus copies of both disks as `disk1.adf`, `disk2.adf`, `drive1.adf`) and `tools/` (these scripts). `start.sh` boots from the three floppy copies; `results/` is the Amiga volume `Results:`. With `mouse_integration = 1` the pointer is absolute: column c, row r of the default view is at host (88.9 + 22.22c, 44.5 + 22.22r). A boot from a hard-drive copy of the program disk stopped after the memory line, so use the floppies. The first file requester after a boot reads the floppy for several seconds. Number gadgets take typing only after Shift+BackSpace, Shift+Delete with the cursor on the last digit.
