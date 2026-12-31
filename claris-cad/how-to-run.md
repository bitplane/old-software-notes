# Running Claris CAD 2.0v3 for verification

The five workshop archives supplied the installer, utilities, tutorial and
help. The application identified itself as **Claris CAD 2.0v3, July 1991**.
The working setup used a 68K System 7.5.3 disk, Quadra 650 ROM, 32 MB guest RAM
and Basilisk II's windowed software renderer on a hidden Xvfb display. The
Basilisk II AppImage was the Korkman x86-64 snapshot from 2026-12-12.
[Basilisk II build](https://github.com/Korkman/macemu-appimage-builder/releases/tag/2026-12-12)
[System and ROM used for the guest](https://github.com/mihaip/infinite-mac/tree/176bc6cf402a937a32606e3d37883fcfe68fde34)

## Recreate the guest

Expand each StuffIt archive with `unar -forks visible`. Keep the Macintosh
file forks when you handle application files. For each of the resulting
Disk Copy images, use the 819,200-byte disk data beginning at offset 84.
For example, this keeps the HFS disk image of program disk 1.

```sh
dd if='Claris CAD program 1.image' of='Claris CAD program 1.dsk' \
    bs=1 skip=84 count=819200 status=none
```

Use writable copies of the System and application media. A working Basilisk II
configuration has these lines, with all file and folder names given as absolute
paths when it is launched from a different directory.

```ini
disk system.dsk
disk Claris CAD program 1.dsk
disk Claris CAD program 2.dsk
disk Claris CAD Help.dsk
disk Claris CAD Utilities.dsk
disk CAD 2.0 Tutorial Files .dsk
rom quadra.rom
extfs share
screen win/1000/740
ramsize 33554432
modelid 14
cpu 4
fpu true
nosound true
nocdrom true
nogui true
jit false
```

The host needed the Mesa GLX/EGL vendor for Xvfb. Use a private
`dbus-run-session` when starting Basilisk II to isolate GTK from other
instances. Set `SDL_VIDEODRIVER=x11` and use the software renderer. The
AppImage can be unpacked with `--appimage-extract` if FUSE is unavailable.
When running the extracted AppRun, set `APPIMAGE` to the absolute path
of the AppImage and `XDG_CACHE_HOME` to a writable session folder. Pass
`--config` with the absolute preference file path. These were sufficient
for the AppImage. The initial Ubuntu interpreter and JIT packages both
crashed after reading the ROM. A Mini vMac Mac II boot reached the desktop
background with the same System image but did not reach a usable Finder
during that attempt.

Open `Claris CAD Installer` on program disk 1. Install on the guest HFS
hard disk. See [the guide](../guide.md) for personalization, memory,
help, XTND and printer setup. The work folder retains the installed
disk as `alt/boot.dsk` along with the media copies and launch configuration.
Quit Claris CAD and shut down from Finder before copying the HFS image.

## Verify files

The native fixtures, Stationery and graphics exports have MacBinary II
wrappers. To restore them to an HFS volume on Linux, use a copy of an HFS
disk image and `hfsutils`. For example:

```sh
hmount transfer.dsk
hcopy -m line-a.cad.bin :
humount
```

Mount the transfer image in the guest and use **File > Open** or Finder.
For the Object Data text, open the exported file in SimpleText. Dragging
it onto the SimpleText application works in Finder even when its creator
code is unset.

Native CAD, Stationery, PICT and MacDraw II output were all reopened
in Claris CAD. PICT and MacDraw II display a conversion notice and open
as CAD documents. The plain Object Data export was opened in SimpleText.
The supplied **FLOORPLAN (Complete)** exercise also opened with color,
dimension text and visible drawing layers. It was used for compatibility
checking only.

## Driving it by script (31 December 2026)

- Screen `win/832/624`, `displaycolordepth 8`. With openbox the Mac screen starts at (96,81) of a 1024x768
  display; at 100 % a drawing inch is 72 pixels and sheet (0,0) is at (165,136).
- Command is `Alt_L`. A tool in a flyout: press on the tool, drag right, release. The flyouts reorder
  so the last used tool comes first.
- Fillet and chamfer worked with the third method icon: drag from one line to the other, then click inside the corner.
- Never close an unsaved drawing without clicking **No** in the dialog, and never click the desktop outside a
  document window: that switches to Finder, and Command-N then makes folders.
