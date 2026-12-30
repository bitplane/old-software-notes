# Running MacDraft 1.2b (and MiniCAD+) in the box

Basilisk II, Quadra 650 ROM, System 7.5.3; files and checksums as in the workshop's Mac notes.
Work folder ~/work/mac-two, display 266. Scripts are in tools/ (they name that
folder and display; change them in lib.sh, start.sh).

1. Put BasiliskII-x86_64.AppImage, Quadra-650.rom, System753.dsk in dl/, the extracted AppImage in
   emu/b2, the archive in dl/. Unpack with `unar -forks hidden`; build.sh makes emu/boot.dsk and
   emu/prefs (8 MB of RAM; displaycolordepth 1 is ignored, it comes up in colour).
2. `tools/box timeout 90 bash scripts/start.sh` boots to the Finder and pauses the emulator.
3. `tools/box timeout 90 bash scripts/act.sh SHOT ACTION...` (coordinates of the 640x480 Mac screen).
4. `scripts/stop.sh all` stops only our own processes. After an unclean stop the next boot asks
   for Return.

Open the program: click in the Macintosh HD window, type the folder name, Cmd-O, then type
"MacDraft", Cmd-O. Cmd = Alt_L.

Traps: open menus do not show in screenshots, but press-move-release on an item works (items are 16
pixels high, the first centred at y=28; separators count). Opening a file takes about 10 s; the
dialog needs 6 s after Cmd-O. act.sh takes its own screenshot at the END under its first argument,
so never give a `shot:` action the same name. Keep each box call under 6 files when reopening.
