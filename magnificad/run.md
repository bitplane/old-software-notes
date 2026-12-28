# Running MagnifiCAD for verification

The release was tried with FS-UAE 3.2.35, an A1200, the workshop’s Kickstart 3.1 ROM, the copied lightweight Workbench 3.1 filesystem, an emulated 68020, 8 MB Fast RAM and 32 MB Zorro III RAM. The ordinary executable and the supplied 68000 executable both started on that system. The 68000 executable was run on the same A1200 configuration.

The working setup is in `~/tmp/oc-try-magnificad`. Its `system/` and `exchange/` are separate guest volumes, and `run.sh` starts a hidden Xvfb and FS-UAE. Pass the numeric display assigned to the current job to the launcher, for example `./run.sh 1049` in this job’s allocation. The workshop’s master workbench and the release archive were left unchanged.

To reproduce the manual installation on a fresh copy, put the contents of the unpacked payload in `SYS:MagnifiCAD`, install the supplied font and library as described in the guide, and make the `MagnifiCAD:` assign. The working copy boots using these added commands in the startup sequence.

```text
C:Assign HELP: LOCALE:Help/english
C:Assign MagnifiCAD: SYS:MagnifiCAD
CD MagnifiCAD:
Run >NIL: MagnifiCAD:MagnifiCAD
```

On the lightweight Workbench, the **Help** menu initially asked for a volume called HELP. The assign above, added after the existing LOCALE assign, made the local AmigaGuide contents open. The original Workbench loop launch was dropped from the copied startup. The Mesa EGL vendor selection in the launcher fixed an Xvfb startup crash on this host. The program itself ran with the stock Amiga display modes. Load `screen.mcadprefs` for the full-height 16-colour screen, or set that mode through Settings and save it.

## Verification record

- A one-line .cd2 saved to the separate Exchange volume. The app reported **File does not exist** when asked to open it at the volume root. The same bytes opened from `PROGDIR:Drawings/`, including after a full emulator restart. The added-point version also reopened after restart.
- Both bundled YanoHouse drawings independently loaded and displayed from `Drawings/`. Their files and pictures were used as evidence only.
- The shapes were all drawn in the GUI. During the loader investigation a scratch copy of the full drawing omitted its text and symbol records to isolate the hang. That scratch drawing reopened, and the released shapes file came from adding a hexagon and using **Save As** in MagnifiCAD. A group variant and a separate symbol-only project were also saved via the GUI and reopened. The grouped sample was verified from a fresh start.
- The mix of reset attempts and hatch tests showed that a full-field stipple can survive project changes in one session. Fresh starts displayed the intended rectangle hatch and white background. One earlier grouping attempt reached Workbench’s Software Failure requester after writing a group file. The final grouping and subsequent fresh reopen succeeded.
- A minimal LF ASCII R12 DXF opened on a fresh run. The same records with CRLF opened empty. On another pass, importing after a hatched native project stalled at **File OK – calculating work area**, so use a fresh session to check an import. The File Type control was grey and read MagnifiCAD even on the successfully imported project.
- A complex native drawing with text stalled at **Loading MagnifiCAD file…** both with and without its symbol reference. A one-item text drawing saved with `MagnifiCAD.000` also stalled in both builds. A symbol-only drawing successfully reopened with its own library file installed.
- The simple one-line PostScript plot was rendered unmodified. The first mixed plot with default transforms did not give a usable page. No physical printer was attached. DXF export and ARexx were unavailable in the public build.
- Global settings saved and loaded through the native Settings menu, and the mode requester showed the saved mode. The build’s native Help viewer also loaded after the local HELP assign.
