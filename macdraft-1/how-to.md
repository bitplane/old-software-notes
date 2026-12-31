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

## Faster: tools/fine (31 December 2026)

Used for ../testdata/fine. Basilisk's `extfs` shows a host folder as the disk "Unix"; MacDraft runs from there, so its own save box opens there and
every saved file is at once a plain file outside (type and creator in `.finf/`, resource forks in `.rsrc/`). Paths in the scripts name the work folder.
`build.sh SIT` once, `start.sh`, `first.py` (puts MacDraft on that disk and opens it); later `restart.sh` (fresh boot disk, then MacDraft).
`go.py jobs NAME...` draws and saves (jobs, jobs2 to jobs5 hold the drawings), `reopen.py [pict] NAME...` opens and photographs. About 15 s a drawing.
- A new window has the program's own settings again: use one window for each drawing.
- Menus are 16 dots an item, `item(title x, n)`; the dialogs' buttons are looked up in the program's resources (`dlg`).
- Rotate: press on a handle and slide sideways, one degree a dot, in steps of 5. The pointer's angle doesn't matter.
- To pull a handle, select the object by its edge first, then press one dot up and left of the corner. Otherwise the object moves.
- Split Poly Handle: choose it, click the corner; that corner is then two, and one can be pulled away.
- Distribute on Line: choose it, then click the line. Edit Pattern, Drawing Size and Option + Fill (ink) work too.
- A polygon can't be left open, and Return doesn't end one. While one is being drawn the menus are dead: double-click first.
- With no window open, clicks go to the Finder behind. After some 300 windows the Mac restarted itself: restart now and then.
- A file renamed outside needs its `.finf` file renamed too, or MacDraft doesn't list it.
