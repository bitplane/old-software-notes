# GFX-CAD startup observations

Two FS-UAE starts used the archive's XCAD executable, supplied overlays and libraries, and a writable copy of the Workbench system. The modified archive startup was treated as provenance. Its documentation identifies an external hardware dongle, which was unavailable for the test.

1. With the supplied CAD startup file, the editor showed its Release 1.0 banner, a default 22 × 17 inch sheet and a partially entered environment command. It subsequently returned to Workbench with software failure `#80000006`.
2. With the CAD startup file replaced by an empty line, the editor reached the blank console and showed its Verbs panel. An attempt to enter `OPEN DRAWING NAME drawings:empty.xdr` was followed by the same software failure. The first failing internal operation could not be isolated. No active drawing, file requester or saved output was observed.

The [startup screen](pictures/startup.png) is from the second run. The [software failure](pictures/software-failure.png) was captured after the attempted open. Both are cropped emulator captures.

No project drawings were created. The template and symbol tests in the [format notes](format.md) were read-only against the supplied archive files. A save/restart/reopen test needs a working GFX-CAD installation with the requisite hardware.

The XCAD executable is 103,852 bytes and the GFXMENU companion is 61,384 bytes before their data and overlays.

## Guide follow-up

The editor was retested from private directory-backed system volumes using the supplied executable and the Kickstart 3.1 revision 40.63 ROM. Each emulator used 2 MiB chip RAM and 8 MiB fast RAM. No run here had the hardware dongle. The HPGL output overlay contains its own dongle prompt. The editor’s software-failure requesters do not identify the failing operation.

| Configuration | Startup and result |
| --- | --- |
| FS-UAE 3.2.35, A1200, 68020, standard overlays | Supplied GFX-CAD startup reached an XCAD software failure `#80000006`. An empty CAD startup reached the blank 22 × 17 inch sheet with the Verbs menu. Attempting `HELP MANUAL COMMAND HELP` also ended at `#80000006` before a document window appeared. |
| FS-UAE 3.2.35, A1200, 68020/68881 profile, supplied 68881 library variants | A startup command sequence for Open New, A4, one line and Save ended at `#80000006` and wrote no file. |
| FS-UAE 3.2.35, A600, 68000, standard overlays | A minimal Shell launch without Workbench ran the startup file set up to open the bundled A-size template as a new drawing. XCAD reported `#80000004` with no displayed drawing. [Screenshot](pictures/fs-uae-a600-failure.png) |
| Amiberry 8.6.0, cycle-exact A600/68000, standard overlays | The same Shell setup and open attempt ended at `#8000000B`. [Screenshot](pictures/amiberry-a600-failure.png) |

The Planet Emulation listings for disks 1, 2 and 4 give the same ADF CRCs as the workshop set. That listing did not provide an independent copy for those disks. [X-Bench](https://www.planetemu.net/en/rom/commodore-amiga-applications-adf/gfx-cad-v3-2-1992-05-14-grafx-computing-disk-1-of-4-x-bench-cr-trsi-h-hook) · [X-Files](https://www.planetemu.net/en/rom/commodore-amiga-applications-adf/gfx-cad-v3-2-1992-05-14-grafx-computing-disk-2-of-4-x-files-cr-trsi-h-hook) · [GFX-Install](https://www.planetemu.net/en/rom/commodore-amiga-applications-adf/gfx-cad-v3-2-1992-05-14-grafx-computing-disk-4-of-4-gfx-install-cr-trsi-h-hook-bootable)

The guide was checked against all eight X-Shell `ACSM` menu bitmaps and their 872 hotspots, the 163 verb–noun entries from `xcdata/vn`, and the plaintext documentation on disk 4. The standalone `XPP` and `XSCRIPT` tools ran from AmigaDOS without XCAD. They produced the four [original converter fixtures](../testdata/README.md). Native editor drawing and exchange fixtures still need a working GFX-CAD installation with the requisite hardware.
